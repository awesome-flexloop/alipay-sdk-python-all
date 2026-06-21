#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntSignFileResult import AntSignFileResult
from alipay.aop.api.domain.AntSignOperatorResult import AntSignOperatorResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignTaskResult(AlipayModel):
    ant_sign_file_result_list: Optional[List[AntSignFileResult]] = None
    ant_sign_operator_result_list: Optional[List[AntSignOperatorResult]] = None
    sign_task_id: Optional[str] = None
    sign_task_status: Optional[str] = None
    sub_biz_no: Optional[str] = None
