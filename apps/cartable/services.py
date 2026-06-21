from apps.cartable import selectors


class CartableService:
    @staticmethod
    def get_dashboard_data(position):
        inbox_qs = selectors.get_inbox_referrals(position)
        pending_qs = selectors.get_pending_action_referrals(position)
        sent_qs = selectors.get_sent_referrals(position)
        done_qs = selectors.get_done_referrals(position)

        return {
            "inbox_count": inbox_qs.count(),
            "pending_count": pending_qs.count(),
            "sent_count": sent_qs.count(),
            "done_count": done_qs.count(),
            "inbox_preview": inbox_qs[:5],
            "pending_preview": pending_qs[:5],
        }
