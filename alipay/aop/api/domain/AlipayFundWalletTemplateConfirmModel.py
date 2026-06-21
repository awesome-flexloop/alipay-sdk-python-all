#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsumeExtend import ConsumeExtend
from alipay.aop.api.domain.GiftCardTemplate import GiftCardTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletTemplateConfirmModel(AlipayModel):
    biz_scene: Optional[str] = None
    consume_extend: Optional[ConsumeExtend] = None
    gift_card_template: Optional[GiftCardTemplate] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    wallet_template_name: Optional[str] = None
