#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Filter import Filter
from alipay.aop.api.domain.Material import Material
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessageLabelSendModel(AlipayModel):
    filter: Optional[Filter] = None
    material: Optional[Material] = None
