#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MongoRollbackTaskDetail(AlipayModel):
    detail_id: Optional[str] = None
    process: Optional[str] = None
    rollback_collection_name: Optional[str] = None
    source_collection_name: Optional[str] = None
    status: Optional[str] = None
