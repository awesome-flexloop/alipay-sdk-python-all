#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniPackageInfo(AlipayModel):
    doc_url: Optional[str] = None
    package_desc: Optional[str] = None
    package_name: Optional[str] = None
    package_open_type: Optional[str] = None
    status: Optional[str] = None
