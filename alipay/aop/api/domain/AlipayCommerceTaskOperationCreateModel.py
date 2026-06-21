#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTaskOperationCreateModel(AlipayModel):
    channel: Optional[str] = None
    cycle: Optional[str] = None
    cycle_type: Optional[str] = None
    desc: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    scene_type: Optional[str] = None
    settle_type: Optional[str] = None
    shop_scope_type: Optional[str] = None
    start_time: Optional[str] = None
    startup_type: Optional[str] = None
    target: Optional[str] = None
    target_type: Optional[str] = None
    task_rule_type: Optional[str] = None
    type: Optional[str] = None
    voucher_template_id: Optional[str] = None
