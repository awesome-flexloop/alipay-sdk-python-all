#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDeployorderDetailQueryModel(AlipayModel):
    biz_create_begin: Optional[str] = None
    biz_ins_name: Optional[str] = None
    page: Optional[str] = None
    size: Optional[str] = None
