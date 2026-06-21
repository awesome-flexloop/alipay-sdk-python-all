#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserFamilyShareRelationsSyncModel(AlipayModel):
    expired_date: Optional[str] = None
    resource_content: Optional[str] = None
    resource_id: Optional[str] = None
    scene_id: Optional[str] = None
    sharing_user_ids: Optional[str] = None
    sharing_user_type: Optional[str] = None
    target_status: Optional[str] = None
    update_date: Optional[str] = None
    user_id: Optional[str] = None
    version_no: Optional[str] = None
