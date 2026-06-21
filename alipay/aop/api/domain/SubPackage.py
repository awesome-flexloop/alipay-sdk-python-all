#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubPackage(AlipayModel):
    build_package_url: Optional[str] = None
    new_build_package_url: Optional[str] = None
    path: Optional[str] = None
    source_url: Optional[str] = None
    type: Optional[str] = None
