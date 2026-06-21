#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayQueryUserSignInfoResponse(AlipayModel):
    applicant_id: Optional[str] = None
    approval_status: Optional[str] = None
    balance_amount: Optional[str] = None
    biz_no: Optional[str] = None
    draw_amount: Optional[str] = None
    draw_interest: Optional[str] = None
    draw_item: Optional[str] = None
    draw_item_detail_id: Optional[str] = None
    is_coextract: Optional[str] = None
    item_creation_time: Optional[str] = None
    item_id: Optional[str] = None
    item_state: Optional[str] = None
    operating_deck: Optional[str] = None
    operating_time: Optional[str] = None
    operator: Optional[str] = None
    rent_monthly_balance: Optional[str] = None
    rental_type: Optional[str] = None
    trans_provincial_label: Optional[str] = None
    user_record_no: Optional[str] = None
