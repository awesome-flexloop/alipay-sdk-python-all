#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiDonationServiceCreateModel(AlipayModel):
    biz_receipt: Optional[str] = None
    bless_content: Optional[str] = None
    device_id: Optional[str] = None
    donation_amount: Optional[str] = None
    donation_date: Optional[str] = None
    donation_number: Optional[str] = None
    donation_type: Optional[str] = None
    donor_name: Optional[str] = None
    external_client_id: Optional[str] = None
    request_id: Optional[str] = None
    terminal_display: Optional[str] = None
