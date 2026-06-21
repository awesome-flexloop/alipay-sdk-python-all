#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryDisplayInfo(AlipayModel):
    card_visual_style: Optional[str] = None
    main_title: Optional[str] = None
    sub_title: Optional[str] = None
