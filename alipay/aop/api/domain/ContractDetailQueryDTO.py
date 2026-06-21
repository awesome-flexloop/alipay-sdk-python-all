#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApproveNodePageGroupDTO import ApproveNodePageGroupDTO
from alipay.aop.api.domain.ContractOpenApiAttachDTO import ContractOpenApiAttachDTO
from alipay.aop.api.domain.OpenApiMatterMemberDTO import OpenApiMatterMemberDTO
from alipay.aop.api.domain.OpenApiPartnerDTO import OpenApiPartnerDTO
from alipay.aop.api.domain.OpenApiPaymentTermsDTO import OpenApiPaymentTermsDTO
from alipay.aop.api.domain.OpenApiPeopleDTO import OpenApiPeopleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractDetailQueryDTO(AlipayModel):
    amount: Optional[str] = None
    amount_type: Optional[str] = None
    apply_end_time: Optional[str] = None
    apply_people: Optional[OpenApiPeopleDTO] = None
    apply_start_time: Optional[str] = None
    approve_node_info_list: Optional[List[ApproveNodePageGroupDTO]] = None
    auto_renew_period: Optional[str] = None
    auto_renew_period_unit: Optional[str] = None
    biz_status: Optional[str] = None
    business_id: Optional[str] = None
    business_line: Optional[str] = None
    chain_sign_order: Optional[str] = None
    comment: Optional[str] = None
    contract_attach_list: Optional[List[ContractOpenApiAttachDTO]] = None
    contract_code: Optional[str] = None
    contract_create_time: Optional[str] = None
    contract_doc: Optional[ContractOpenApiAttachDTO] = None
    contract_duration: Optional[str] = None
    contract_duration_unit: Optional[str] = None
    contract_name: Optional[str] = None
    contract_partner_a_list: Optional[List[OpenApiPartnerDTO]] = None
    contract_partner_b_list: Optional[List[OpenApiPartnerDTO]] = None
    contract_sign_type: Optional[str] = None
    contract_tempalte_code: Optional[str] = None
    corp_entity_list: Optional[str] = None
    currency: Optional[str] = None
    delivery_type: Optional[str] = None
    effect_time: Optional[str] = None
    effect_type: Optional[str] = None
    expire_time: Optional[str] = None
    first_contract_type: Optional[str] = None
    give_back_type: Optional[str] = None
    gm_mofified: Optional[str] = None
    gmt_create: Optional[str] = None
    in_charge_people_list: Optional[List[OpenApiPeopleDTO]] = None
    in_effect_type: Optional[str] = None
    invoice_target: Optional[str] = None
    invoice_type: Optional[str] = None
    is_template: Optional[str] = None
    legal_peoples: Optional[List[OpenApiPeopleDTO]] = None
    matter_code: Optional[str] = None
    matter_member_list: Optional[List[OpenApiMatterMemberDTO]] = None
    number: Optional[str] = None
    other_relate_company_list: Optional[List[OpenApiPartnerDTO]] = None
    our_relate_company_list: Optional[List[OpenApiPartnerDTO]] = None
    payer: Optional[str] = None
    payment_terms_list: Optional[List[OpenApiPaymentTermsDTO]] = None
    remarks_on_printing: Optional[str] = None
    seal_order: Optional[str] = None
    second_contract_type: Optional[str] = None
    show_biz_status: Optional[str] = None
    sign_instant_id: Optional[str] = None
    source_system_id: Optional[str] = None
    tanant: Optional[str] = None
    tax_rate: Optional[str] = None
