#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtTemplateConf import ExtTemplateConf
from alipay.aop.api.domain.PreOrderExtInfo import PreOrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoPreorderCreateModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_time: Optional[str] = None
    custom_temp_conf: Optional[str] = None
    expire_aisle_data: Optional[str] = None
    ext_template_conf: Optional[ExtTemplateConf] = None
    extend_params: Optional[PreOrderExtInfo] = None
    freeze_amount: Optional[str] = None
    isv_pid: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    partner_user_identifier: Optional[str] = None
    pay_aisle_data: Optional[str] = None
    sign_aisle_data: Optional[str] = None
    template_id: Optional[str] = None
    timeout_express: Optional[str] = None
