#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntSignFileRequest import AntSignFileRequest
from alipay.aop.api.domain.AntSignUserInfoRequest import AntSignUserInfoRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignTaskRequest(AlipayModel):
    ant_sign_file_request_list: Optional[List[AntSignFileRequest]] = None
    ant_sign_user_info_request_list: Optional[List[AntSignUserInfoRequest]] = None
    description: Optional[str] = None
    related_business: Optional[str] = None
    sub_biz_no: Optional[str] = None
