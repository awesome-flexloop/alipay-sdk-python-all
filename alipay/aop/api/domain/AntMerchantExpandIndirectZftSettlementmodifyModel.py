#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DefaultSettleRule import DefaultSettleRule
from alipay.aop.api.domain.SettleCardInfo import SettleCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftSettlementmodifyModel(AlipayModel):
    alipay_logon_id: Optional[str] = None
    biz_cards: Optional[SettleCardInfo] = None
    default_settle_rule: Optional[DefaultSettleRule] = None
    license_auth_letter_image: Optional[str] = None
    smid: Optional[str] = None
