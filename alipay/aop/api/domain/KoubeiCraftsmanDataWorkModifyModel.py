#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCraftsmanDataWorkModifyModel(AlipayModel):
    auth_code: Optional[str] = None
    title: Optional[str] = None
    work_id: Optional[str] = None
