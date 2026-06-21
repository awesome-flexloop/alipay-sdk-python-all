#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumeExtend import ConsumeExtend
from alipay.aop.api.domain.WalletMerchantChargeInfo import WalletMerchantChargeInfo
from alipay.aop.api.domain.WalletUseRule import WalletUseRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletTemplateCreateModel(AlipayModel):
    biz_identity: Optional[str] = None
    biz_scene: Optional[str] = None
    charge_info_list: Optional[List[WalletMerchantChargeInfo]] = None
    consume_extend: Optional[ConsumeExtend] = None
    has_large_details_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    support_merchant_charge: Optional[str] = None
    support_wallet_use_rule_define: Optional[str] = None
    wallet_template_name: Optional[str] = None
    wallet_use_rule: Optional[WalletUseRule] = None
