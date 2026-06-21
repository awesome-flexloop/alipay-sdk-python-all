#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdFileConvertCreateModel(AlipayModel):
    emp_id: Optional[str] = None
    file_path: Optional[str] = None
    source_system_id: Optional[str] = None
    target_type: Optional[str] = None
    tenant: Optional[str] = None
