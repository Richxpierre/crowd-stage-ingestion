"""Read-only Manus authentication and budget-readiness check. Creates no task."""
import json
from collector.client import Client
from collector.manus_backup import ManusClient

def main():
    client=ManusClient()
    try:
        readiness=client.authenticate()
        usage=client.usage()
        report={'p_allowance':usage['allowance'],'p_available':usage['available'],
                'p_spent':usage['spent'],'p_reset_at':usage['reset_at']}
        Client().request('POST','rpc/record_manus_credit_snapshot',json=report)
        print(json.dumps({**readiness,'credits':usage}))
    finally:client.close()

if __name__=='__main__':main()

