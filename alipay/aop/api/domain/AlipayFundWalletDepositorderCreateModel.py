#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParticipantForm import ParticipantForm
from alipay.aop.api.domain.ValidateUserPrincipal import ValidateUserPrincipal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletDepositorderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    effective_end_date: Optional[str] = None
    expand_amount: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[ParticipantForm] = None
    platform: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    time_expire: Optional[str] = None
    user_wallet_id: Optional[str] = None
    valid_date: Optional[str] = None
    validate_user_principal_list: Optional[List[ValidateUserPrincipal]] = None
