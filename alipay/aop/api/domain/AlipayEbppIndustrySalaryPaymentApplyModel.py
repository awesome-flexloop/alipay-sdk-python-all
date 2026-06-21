#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySalaryPaymentApplyModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    currency: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_way: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_branch_name: Optional[str] = None
    payee_card_no: Optional[str] = None
    payee_cert_no: Optional[str] = None
    payee_contact_line: Optional[str] = None
    payee_mobile: Optional[str] = None
    payee_name: Optional[str] = None
    payer_card_no: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    scene_tag: Optional[str] = None
    sign_xml: Optional[str] = None
    type: Optional[str] = None
