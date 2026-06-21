#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntSignFile import AntSignFile
from alipay.aop.api.domain.AntSignUserInfo import AntSignUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthcaApplyantsignCreateModel(AlipayModel):
    ant_sign_file_list: Optional[List[AntSignFile]] = None
    ant_sign_user_info_list: Optional[List[AntSignUserInfo]] = None
    biz_type: Optional[str] = None
    request_id: Optional[str] = None
