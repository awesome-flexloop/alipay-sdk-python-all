#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardTemplateSale import CardTemplateSale
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardTemplatequickModifyModel(AlipayModel):
    card_template_id: Optional[str] = None
    online_sale_switch: Optional[str] = None
    online_show_switch: Optional[str] = None
    sale_info: Optional[CardTemplateSale] = None
    saleable_count: Optional[str] = None
