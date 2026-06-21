#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineInviteNewerSummaryInfo(AlipayModel):
    ext_info: Optional[str] = None
    partner_id: Optional[str] = None
    pid: Optional[str] = None
    report_date: Optional[str] = None
    user_bind_card_count: Optional[str] = None
    user_bind_card_settle_count: Optional[str] = None
    user_cert_count: Optional[str] = None
    user_cert_settle_count: Optional[str] = None
    user_consume_count: Optional[str] = None
    user_consume_settle_count: Optional[str] = None
    user_prize_count: Optional[str] = None
