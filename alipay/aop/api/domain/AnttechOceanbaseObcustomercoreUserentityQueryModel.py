#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObcustomercoreUserentityQueryModel(AlipayModel):
    entity_type: Optional[str] = None
    eq_name: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
