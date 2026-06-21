#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessInfoRequest import BusinessInfoRequest
from alipay.aop.api.domain.NotifyEventParam import NotifyEventParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspBusinessNotifyModel(AlipayModel):
    biz_id: Optional[str] = None
    business_list: Optional[List[BusinessInfoRequest]] = None
    isv_pid: Optional[str] = None
    label_out_no: Optional[str] = None
    notify_event_param: Optional[NotifyEventParam] = None
    org_out_id: Optional[str] = None
    scene_code: Optional[str] = None
    vid: Optional[str] = None
