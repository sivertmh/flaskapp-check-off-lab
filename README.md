# Check-off Lab

Setter på en enkel måte bind-adress i mariadb config til 0.0.0.0 istedenfor 127.0.0.1:

```bash
sudo sed -i 's/bind-address\s*=\s*127.0.0.1/bind-address = 0.0.0.0/' /etc/mysql/mariadb.conf.d/50-server.cnf
sudo systemctl restart mariadb
```
