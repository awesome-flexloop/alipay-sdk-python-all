#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseFunctionQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    desc: Optional[str] = None
    function_name: Optional[str] = None
    function_name_like: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
