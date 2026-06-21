#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TestCaseDomain(AlipayModel):
    action: Optional[str] = None
    case_id: Optional[str] = None
    collection_id: Optional[str] = None
    desc: Optional[str] = None
    ext_infos: Optional[str] = None
    priority: Optional[str] = None
