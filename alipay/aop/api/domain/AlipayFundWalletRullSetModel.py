#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WalletUseRule import WalletUseRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletRullSetModel(AlipayModel):
    biz_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    type: Optional[str] = None
    wallet_template_id: Optional[str] = None
    wallet_use_rule: Optional[WalletUseRule] = None
