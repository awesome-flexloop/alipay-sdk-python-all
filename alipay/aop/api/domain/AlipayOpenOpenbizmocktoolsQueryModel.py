#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmocktoolsQueryModel(AlipayModel):
    app_number: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    condition: Optional[str] = None
    env: Optional[str] = None
    group_id: Optional[str] = None
    interface_name: Optional[str] = None
    oid: Optional[str] = None
    operation_type: Optional[str] = None
    pid: Optional[str] = None
    service: Optional[str] = None
