#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftFileUrlQueryModel(AlipayModel):
    file_id: Optional[str] = None
    file_type: Optional[str] = None
    is_private: Optional[str] = None
