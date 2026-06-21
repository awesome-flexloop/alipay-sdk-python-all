#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpusSyncResult(AlipayModel):
    exception_count: Optional[str] = None
    ext_info: Optional[str] = None
    insert_count: Optional[str] = None
    modified_count: Optional[str] = None
