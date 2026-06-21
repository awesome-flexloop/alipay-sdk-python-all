#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCraftsmanDataWorkDeleteModel(AlipayModel):
    auth_code: Optional[str] = None
    craftsman_id: Optional[str] = None
    work_ids: Optional[str] = None
