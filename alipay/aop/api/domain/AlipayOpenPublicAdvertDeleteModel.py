#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicAdvertDeleteModel(AlipayModel):
    advert_group: Optional[str] = None
    advert_id: Optional[str] = None
