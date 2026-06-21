#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseHttpaccessDomainQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    force_https: Optional[str] = None
    is_custom: Optional[str] = None
    name: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
