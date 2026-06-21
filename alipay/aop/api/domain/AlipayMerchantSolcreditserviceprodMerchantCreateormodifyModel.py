#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OtherSettleAccountDTO import OtherSettleAccountDTO
from alipay.aop.api.domain.PromiseConfigDTO import PromiseConfigDTO
from alipay.aop.api.domain.RiskConfigDTO import RiskConfigDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolcreditserviceprodMerchantCreateormodifyModel(AlipayModel):
    alipay_settlement_account: Optional[str] = None
    app_jump_link: Optional[str] = None
    contact_email: Optional[str] = None
    contact_number: Optional[str] = None
    isv_separate_ledger_rate: Optional[str] = None
    logo_url: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_name: Optional[str] = None
    other_settle_account_list: Optional[List[OtherSettleAccountDTO]] = None
    promise_config: Optional[PromiseConfigDTO] = None
    risk_config: Optional[RiskConfigDTO] = None
    scene_code: Optional[str] = None
    smid: Optional[str] = None
