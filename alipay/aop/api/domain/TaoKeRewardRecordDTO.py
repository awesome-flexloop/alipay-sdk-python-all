#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaoKeRewardRecordDTO(AlipayModel):
    guided_open_id: Optional[str] = None
    guided_uid: Optional[str] = None
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    reward_amount: Optional[str] = None
    status: Optional[str] = None
    task_instance_id: Optional[str] = None
