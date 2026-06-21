#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionAccountCreateModel(AlipayModel):
    auto_refund: Optional[str] = None
    biz_scene: Optional[str] = None
    merchant_alipay_open_id: Optional[str] = None
    merchant_alipay_uid: Optional[str] = None
    out_user_id: Optional[str] = None
    parent_ext_account_name: Optional[str] = None
    parent_ext_account_no: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_contact_line: Optional[str] = None
    payee_participant_id: Optional[str] = None
    payee_participant_name: Optional[str] = None
    payee_participant_type: Optional[str] = None
    payer_participant_id: Optional[str] = None
    payer_participant_name: Optional[str] = None
    payer_participant_type: Optional[str] = None
    special_funds_amount: Optional[str] = None
    special_funds_currency: Optional[str] = None
    sub_account_type: Optional[str] = None
