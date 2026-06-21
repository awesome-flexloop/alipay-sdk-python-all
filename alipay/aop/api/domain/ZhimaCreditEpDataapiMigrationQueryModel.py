#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDataapiMigrationQueryModel(AlipayModel):
    api_method: Optional[str] = None
    api_name: Optional[str] = None
    api_params: Optional[str] = None
