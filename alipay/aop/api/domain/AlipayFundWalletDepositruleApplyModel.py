#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DepositRuleBizParam import DepositRuleBizParam
from alipay.aop.api.domain.ParticipantForm import ParticipantForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletDepositruleApplyModel(AlipayModel):
    biz_scene: Optional[str] = None
    deposit_notify_url: Optional[str] = None
    deposit_rule_biz_param: Optional[DepositRuleBizParam] = None
    deposit_rule_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_info: Optional[ParticipantForm] = None
    product_code: Optional[str] = None
    user_wallet_id: Optional[str] = None
