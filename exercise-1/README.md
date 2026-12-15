# Django and message queues

The two services live under [`Codes/`](Codes/). The web app presents the registration and status forms. Registration stores the request and image references, then publishes its ID to the RabbitMQ queue. The worker consumes the ID, loads the image references, calls the verification provider, saves the outcome and uses the mail provider to send a notification.

| User action | Application behavior |
| --- | --- |
| Open `/register/` | Render the registration form |
| Submit `/register/` | Store a request, queue the verification job and return its reference |
| Open `/check/` | Render the status form |
| Submit `/check/` | Look up the request and check the submitted identity fields before returning its state |

Install the separate [web](Codes/djangoProject/requirements.txt) and [worker](Codes/service/requirements.txt) dependency sets in local environments. Configure each service's Django and PostgreSQL settings, RabbitMQ with `RABBITMQ_URL`, and the web service's object-storage settings. The worker reads `IMAGGA_API_KEY`, `IMAGGA_API_SECRET`, `MAILGUN_DOMAIN`, `MAILGUN_API_KEY` and `MAILGUN_FROM` from its environment. Run migrations from the web service before starting verification. The worker starts a blocking RabbitMQ consumer as soon as Django loads its app configuration. [Service architecture](../docs/exercise-architecture.png)
