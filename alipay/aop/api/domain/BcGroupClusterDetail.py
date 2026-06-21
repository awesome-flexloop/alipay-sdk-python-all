#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BcGroupClusterDetail(AlipayModel):
    auto_create_group: Optional[str] = None
    cluster_admin_ids: Optional[str] = None
    cluster_id: Optional[str] = None
    cluster_name: Optional[str] = None
    default_admin_ids: Optional[str] = None
    default_group_name: Optional[str] = None
    default_master_id: Optional[str] = None
