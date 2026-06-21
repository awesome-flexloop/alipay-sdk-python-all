#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenFormFieldDO import OpenFormFieldDO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardFormtemplateSetModel(AlipayModel):
    fields: Optional[OpenFormFieldDO] = None
    template_id: Optional[str] = None
