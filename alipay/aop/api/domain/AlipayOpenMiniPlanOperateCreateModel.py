#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PlanOperateContent import PlanOperateContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPlanOperateCreateModel(AlipayModel):
    app_belong: Optional[str] = None
    gift_template_id: Optional[str] = None
    oper_app_id: Optional[str] = None
    pid: Optional[str] = None
    plan_content: Optional[List[PlanOperateContent]] = None
    plan_name: Optional[str] = None
    scene: Optional[str] = None
    service_list: Optional[str] = None
    type: Optional[str] = None
