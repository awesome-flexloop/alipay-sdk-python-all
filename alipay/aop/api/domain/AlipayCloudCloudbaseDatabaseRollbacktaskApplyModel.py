#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MongoRollbackCollection import MongoRollbackCollection
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseDatabaseRollbacktaskApplyModel(AlipayModel):
    archive_time: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    rollback_collections: Optional[List[MongoRollbackCollection]] = None
