#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChannelDetailParams import ChannelDetailParams
from alipay.aop.api.domain.InstallmentInfo import InstallmentInfo
from alipay.aop.api.domain.PrePayOperationInfo import PrePayOperationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayChannelPromoInfo(AlipayModel):
    channel_balance: Optional[str] = None
    channel_code: Optional[str] = None
    channel_detail_params: Optional[ChannelDetailParams] = None
    channel_enable: Optional[str] = None
    channel_index: Optional[str] = None
    channel_logo: Optional[str] = None
    channel_name: Optional[str] = None
    channel_operation_info: Optional[str] = None
    installment_info_list: Optional[List[InstallmentInfo]] = None
    operation_list: Optional[List[PrePayOperationInfo]] = None
