#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpElement import EpElement
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpInfo(AlipayModel):
    ep_element_list: Optional[List[EpElement]] = None
