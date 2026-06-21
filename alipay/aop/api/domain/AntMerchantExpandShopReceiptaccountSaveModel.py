#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopReceiptaccountSaveModel(AlipayModel):
    promise: Optional[str] = None
    receipt_account_id: Optional[str] = None
    shop_id: Optional[str] = None
