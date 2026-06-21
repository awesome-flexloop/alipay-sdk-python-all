#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotVspOrgUserAddUserInfoRequest import IotVspOrgUserAddUserInfoRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspUserCreateModel(AlipayModel):
    component_out_id: Optional[str] = None
    isv_pid: Optional[str] = None
    org_out_id: Optional[str] = None
    user_info_list: Optional[List[IotVspOrgUserAddUserInfoRequest]] = None
