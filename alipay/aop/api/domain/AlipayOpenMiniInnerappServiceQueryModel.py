#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappServiceQueryModel(AlipayModel):
    app_origin: Optional[str] = None
    app_sub_type: Optional[str] = None
    include_offline: Optional[str] = None
    keyword: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    show_type: Optional[str] = None
