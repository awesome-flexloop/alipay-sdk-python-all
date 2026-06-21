#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InteligentGeneralMerchantPromo import InteligentGeneralMerchantPromo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentMerchantPromo(AlipayModel):
    general_promo: Optional[InteligentGeneralMerchantPromo] = None
    promo_type: Optional[str] = None
