#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppGroupRelationshipExt import AppGroupRelationshipExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppGroupExt(AlipayModel):
    app_group_relationship_ext: Optional[List[AppGroupRelationshipExt]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    owner_id: Optional[str] = None
    owner_type: Optional[str] = None
