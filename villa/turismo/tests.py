from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from urllib.parse import parse_qs, urlparse
from .models import Solicitud


class FormularioTests(TestCase):
    def test_comment_generates_ticket_and_account_options_remain_available(self):
        usuario = User.objects.create_user(
            username='visitante',
            password='Prueba-segura-123',
        )
        self.client.force_login(usuario)

        response = self.client.get(reverse('formulario'))
        self.assertNotContains(response, 'Crear cuenta')

        response = self.client.post(reverse('formulario'), {
            'nombre': 'Visitante',
            'telefono': '5551234567',
            'comentarios': 'Me gustó la visita.',
        })

        solicitud = Solicitud.objects.get()
        boleto_url = reverse(
            'boleto_comentario',
            kwargs={'token': solicitud.boleto_token},
        )
        self.assertRedirects(response, boleto_url)
        self.assertEqual(solicitud.usuario, usuario)
        self.assertEqual(solicitud.telefono, '525551234567')
        self.assertEqual(solicitud.comentarios, 'Me gustó la visita.')

        response = self.client.get(boleto_url)
        self.assertContains(response, 'Pase de visitante')
        self.assertContains(response, 'Visitante')
        self.assertContains(response, 'Me gustó la visita.')
        self.assertContains(response, f'Folio #{solicitud.pk}')
        self.assertContains(response, 'Enviar boleto por WhatsApp')
        self.assertContains(response, 'wa.me/525551234567')
        mensaje = parse_qs(
            urlparse(response.context['boleto']['whatsapp_url']).query
        )['text'][0]
        self.assertIn(f'http://testserver{boleto_url}', mensaje)

        response = self.client.get(reverse('formulario'))
        self.assertContains(response, 'Tu comentario se envió correctamente.')
        self.assertContains(response, 'Crear cuenta')
        self.assertContains(response, 'Iniciar sesión')

        response = self.client.get(reverse('formulario'))
        self.assertNotContains(response, 'Crear cuenta')

    def test_unknown_ticket_token_returns_not_found(self):
        response = self.client.get(
            reverse(
                'boleto_comentario',
                kwargs={'token': '00000000-0000-0000-0000-000000000000'},
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_invalid_phone_does_not_save_comment_or_generate_ticket(self):
        response = self.client.post(reverse('formulario'), {
            'nombre': 'Visitante',
            'telefono': 'no es un teléfono',
            'comentarios': 'Me gustó la visita.',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ingresa un número de teléfono válido.')
        self.assertEqual(Solicitud.objects.count(), 0)

    def test_international_phone_is_normalized_for_whatsapp(self):
        response = self.client.post(reverse('formulario'), {
            'nombre': 'Visitante',
            'telefono': '+1 (415) 555-2671',
            'comentarios': 'Me gustó la visita.',
        })

        self.assertEqual(response.status_code, 302)
        solicitud = Solicitud.objects.get()
        self.assertEqual(solicitud.telefono, '14155552671')

    def test_leaving_admin_closes_admin_session(self):
        administrador = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='Prueba-segura-123',
        )
        self.client.force_login(administrador)

        self.client.get(reverse('admin:index'))
        self.assertIn('_auth_user_id', self.client.session)

        self.client.get(reverse('inicio'))
        self.assertNotIn('_auth_user_id', self.client.session)

        response = self.client.get(reverse('admin:index'))
        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={reverse('admin:index')}",
        )
