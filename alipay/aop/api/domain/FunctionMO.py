#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FunctionMO(AlipayModel):
    description: Optional[str] = None
    function_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    image_name: Optional[str] = None
    quota_name: Optional[str] = None
    status: Optional[str] = None
