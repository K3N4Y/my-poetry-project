```mermaid
erDiagram
    USER ||--o{ USER_ROLE : "has"
    ROLE ||--o{ USER_ROLE : "assigned to"
    
    USER {
        UUID id PK
        string email
        string full_name
        string document_number
        float risk_score
        enum trust_level
        boolean is_active
        datetime last_login
    }

    ROLE {
        UUID id PK
        string name
        string description
        boolean is_active
    }

    USER_ROLE {
        UUID user_id FK
        UUID role_id FK
    }
```

## Descripción de la Relación

La relación entre `User` y `Role` es **Many-to-Many** (Muchos a Muchos), implementada a través de una tabla de asociación llamada `user_roles`.

- Un **Usuario** puede tener múltiples **Roles**.
- Un **Rol** puede estar asignado a múltiples **Usuarios**.
- La tabla intermedia `user_roles` contiene las claves foráneas (`user_id`, `role_id`) que vinculan las dos entidades.
