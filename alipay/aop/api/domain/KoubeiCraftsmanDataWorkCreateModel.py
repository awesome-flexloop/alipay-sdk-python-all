#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CraftsmanWorkCreateOpenModel import CraftsmanWorkCreateOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCraftsmanDataWorkCreateModel(AlipayModel):
    auth_code: Optional[str] = None
    craftsman_id: Optional[str] = None
    shop_ids: Optional[str] = None
    works: Optional[List[CraftsmanWorkCreateOpenModel]] = None
