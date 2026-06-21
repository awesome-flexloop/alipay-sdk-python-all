#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftOwnassetUserQueryModel(AlipayModel):
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
