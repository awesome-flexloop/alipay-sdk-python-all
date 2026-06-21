#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodLightserprogressSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    inst_action_url: Optional[str] = None
    inst_apply_order_no: Optional[str] = None
    inst_node_code: Optional[str] = None
    inst_policy_no: Optional[str] = None
    inst_prod_item_no: Optional[str] = None
    inst_progress_no: Optional[str] = None
    order_create_time: Optional[str] = None
    progress_create_time: Optional[str] = None
