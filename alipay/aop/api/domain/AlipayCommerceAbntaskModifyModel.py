#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperateTask import OperateTask
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAbntaskModifyModel(AlipayModel):
    operate_task_list: Optional[List[OperateTask]] = None
    operation_time: Optional[str] = None
    operator_id: Optional[str] = None
    operator_nick: Optional[str] = None
