#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntSignUrlResult import AntSignUrlResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAntSignResult(AlipayModel):
    ant_sign_url_result_list: Optional[List[AntSignUrlResult]] = None
    our_user_id: Optional[str] = None
    related_business: Optional[str] = None
    sign_task_id: Optional[str] = None
    sub_biz_no: Optional[str] = None
