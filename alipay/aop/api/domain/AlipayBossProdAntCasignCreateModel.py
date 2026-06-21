#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntSignTaskRequest import AntSignTaskRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntCasignCreateModel(AlipayModel):
    ant_sign_task_request_list: Optional[List[AntSignTaskRequest]] = None
    app_name: Optional[str] = None
    biz_name: Optional[str] = None
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    business_line_code: Optional[str] = None
    callback_url: Optional[str] = None
    expire_date: Optional[str] = None
    scene_code: Optional[str] = None
    sign_task_type: Optional[str] = None
    sign_version: Optional[str] = None
    tenant: Optional[str] = None
