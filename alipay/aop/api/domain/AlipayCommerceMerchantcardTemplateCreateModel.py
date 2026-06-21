#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantCardTemplate import MerchantCardTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardTemplateCreateModel(AlipayModel):
    card_template: Optional[MerchantCardTemplate] = None
