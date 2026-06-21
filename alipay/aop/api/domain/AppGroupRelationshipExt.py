#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppGroupRelationshipExt(AlipayModel):
    app_number: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_id: Optional[str] = None
    id: Optional[str] = None
