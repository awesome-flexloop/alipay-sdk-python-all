#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyWordInfo import KeyWordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubServiceKeyWordInfo(AlipayModel):
    app_name: Optional[str] = None
    keyword_info: Optional[List[KeyWordInfo]] = None
    mini_app_id: Optional[str] = None
    sub_service_code: Optional[str] = None
    sub_service_desc: Optional[str] = None
    sub_service_name: Optional[str] = None
    sub_service_status: Optional[str] = None
