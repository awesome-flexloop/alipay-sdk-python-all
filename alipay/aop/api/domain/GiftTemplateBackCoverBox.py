#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftTemplateBackCoverBox(AlipayModel):
    image_url: Optional[str] = None
    special_shaped_url: Optional[str] = None
