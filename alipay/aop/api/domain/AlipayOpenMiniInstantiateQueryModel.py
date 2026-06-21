#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInstantiateQueryModel(AlipayModel):
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    query_full: Optional[str] = None
    template_id: Optional[str] = None
